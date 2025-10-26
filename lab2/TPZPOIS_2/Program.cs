int sizeChord = 8;

public class FingerTable(int id, int real_id)
{
    int id = id;
    int real_id = real_id;
}

public class ChordNode
{
    public int id;
    public List<FingerTable> fingerTable;
    public int[] interval;
    public int successor;
    public int predecessor;

    public ChordNode(int id, int sizeChord)
    {
        this.id = id;
        CreateFingertable(sizeChord, id);
        interval = [-1, -1];
        this.successor = -1;
        this.predecessor = -1;
    }
    void CreateFingertable(int sizeChord, int id)
    {
        int n = 1;
        int i = 0;

        while (n < sizeChord)
        {
            this.fingerTable.Add(new FingerTable(id + n, -1));
            n *= 2;
            i += 1;
        }
    }
}

public class Chord(int sizeChord)
{ 
    public List<ChordNode> chordNodes;
    private int sizeChord = sizeChord;

    public void AddNode(ChordNode node)
    {
        if (chordNodes.Count() == 0 )
        {
            chordNodes = new List<ChordNode>();
            node.successor = node.id;
            node.predecessor = node.id;
            node.interval = [node.id + 1, sizeChord];
        }
    }

    public FingerTable UpdateFinferTble(List<FingerTable> table)
    {
        for (int i = 0; i < table.Count(); i++)
        {

        }
    }
}
